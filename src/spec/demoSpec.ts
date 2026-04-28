// Spec 升级版（支持 select，改变了属性名如 field -> model, prop）
export const spec = {
  form: [
    { type: 'input', label: '姓名', model: 'name' },
    { type: 'number', label: '年龄', model: 'age' },
    {
      type: 'select',
      label: '性别',
      model: 'gender',
      options: [
        { label: '男', value: 1 },
        { label: '女', value: 2 }
      ]
    }
  ],
  table: [
    { label: '姓名', prop: 'name' },
    { label: '年龄', prop: 'age' },
    { label: '性别', prop: 'gender' }
  ]
}
