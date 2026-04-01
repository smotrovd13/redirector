export default defineAppConfig({
  ui: {
    ////////////////////
    colors: {
      primary: 'zinc',
      neutral: 'zinc',
    },
    ////////////////////
    link: {
      base: `
        text-sm
        focus:outline-none
      `
    },
    ////////////////////
    form: {
      base: `
        space-y-4
      `
    },
    ////////////////////
    formField: {
      slots: {
        root: `
          w-full h-auto
        `,
        label: `
          text-xs text-muted 
          font-semibold ml-1.5
        `,
        hint: `
          mr-1.5
          text-xs [&_a]:text-xs
          text-muted font-semibold
        `
      }
    },
    ////////////////////
    input: {
      slots: {
        root: `
          w-full
        `
      },
      defaultVariants: {
        size: 'lg',
        variant: 'subtle',
      },
      compoundVariants: [
        {
          variant: 'subtle',
          class: `
            rounded-lg
            bg-primary/5
            dark:bg-primary/10
            focus:ring-accented
            disabled:opacity-100
            focus-visible:ring-muted
          `
        }
      ]
    },
    ////////////////////
    inputNumber: {
      slots: {
        root: `
          w-full
        `,
        increment: `
          hidden
        `,
        decrement: `
          hidden
        `
      },
      defaultVariants: {
        size: 'lg',
        variant: 'subtle',
      },
      compoundVariants: [
        {
          variant: 'subtle',
          class: `
            [&]:px-3 
            text-right
            
            rounded-lg
            bg-primary/5
            dark:bg-primary/10
            focus:ring-accented
            disabled:opacity-100
            focus-visible:ring-muted
          `
        }
      ]
    },
    ////////////////////
    button: {
      defaultVariants: {
        size: 'lg',
        variant: 'subtle',
      },
      compoundVariants: [
        {
          variant: 'link',
          class: `
            cursor-pointer
            text-highlighted
            hover:text-highlighted
          `
        },
        {
          variant: 'subtle',
          class: `
            w-max h-max
            tracking-normal
            font-semibold text-sm
            cursor-pointer rounded-lg
          `,
        }
      ],
    },
    ////////////////////
    modal: {
      slots: {
        body: `
          mx-6
          sm:px-0 px-0
          sm:py-3 py-3
        `,
        overlay: `
        [&]:bg-black/30
        `,
        header: `
          mx-6
          sm:px-0 px-0
          sm:text-lg text-lg
        `,
        footer: `
          gap-4
          sm:px-0 px-0
          justify-end mx-6
        `,
        close: `
          rounded-full absolute
          cursor-pointer top-auto
        `,
        content: `
          [&]:dark:border
          [&]:dark:divide-y-0
          [&]:dark:border-muted

          [&]:ring-0 [&]:dark:bg-black
          [&]:max-w-none [&]:rounded-2xl
        `,
      },
      compoundVariants: [
        {
          class: {
            content: `
              [&]:rounded-0
            `
          },
          fullscreen: true,
        },
      ]
    },
    ////////////////////
    tabs: {
      defaultVariants: {
        size: 'lg',
        variant: 'link',
      },
      compoundVariants: [
        {
          variant: 'link',
          class: {
            indicator: `
              h-0.5 bg-black
            `
          }
        }
      ]
    },
    toast: {
      slots: {
        description: `
          whitespace-pre-line
        `
      }
    },
    ////////////////////
    alert: {
      slots: {
        root: `
          shrink-0
          whitespace-pre-line
        `
      },
      defaultVariants: {
        variant: 'subtle'
      },
    },
    ////////////////////
    empty: {
      defaultVariants: {
        variant: 'naked'
      },
      compoundVariants: [
        {
          variant: 'naked',
          class: {
            avatar: `
              size-28
              bg-transparent
              [&>svg]:size-28
              [&>svg]:text-dimmed
            `
          }
        }
      ]
    },
    ////////////////////
    accordion: {
      slots: {
        trigger: `
          focus-visible:outline-none
        `
      }
    },
    ////////////////////
    pricingTable: {
      slots: {
        tier: `
          [&]:p-3
        `,
        tierTitleWrapper: `
          justify-center
        `,
      },
      variants: {
        highlight: {
          true: {
            td: `
              bg-primary/5
            `,
            item: `
              bg-primary/5
            `,
            tier: `
              bg-primary/5
              [&]:rounded-t-xl
            `,

          }
        }
      }
    }
    ////////////////////
  }
});